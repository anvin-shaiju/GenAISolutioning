import json
import boto3
import logging
from transformers import GPT2Tokenizer

# Configure logging
logger = logging.getLogger()
logger.setLevel(logging.INFO)

# Initialize Bedrock client
bedrock_client = boto3.client('bedrock-runtime', region_name='us-east-1')

# Initialize the tokenizer
tokenizer = GPT2Tokenizer.from_pretrained("gpt2")

# Updated Pricing for Amazon Nova Pro
price_per_1000_input_tokens = 0.0008
price_per_1000_output_tokens = 0.0032

def count_tokens(text):
    tokens = tokenizer.encode(text)
    return len(tokens)

def invoke_nova_pro(user_message):
    try:
        # Prepare the request payload for Amazon Nova Pro
        payload = {
            "messages": [
                {"role": "user", "content": [{"text": user_message}]}
            ],
            "inferenceConfig": {
                "maxTokens": 512,
                "stopSequences": [],
                "temperature": 0.7,
                "topP": 0.9
            }
        }
        
        # Count input tokens
        input_token_count = count_tokens(json.dumps(payload))
        
        # Invoke the Nova model
        response = bedrock_client.invoke_model(
            modelId='amazon.nova-pro-v1:0',
            body=json.dumps(payload),
            accept='application/json',
            contentType='application/json'
        )
        
        # Process the response
        response_body = json.loads(response["body"].read())
        logger.info("Full Bedrock Response: %s", json.dumps(response_body, indent=2))
        
        bot_reply = ""
        if response_body and "output" in response_body:
            message = response_body["output"].get("message", {})
            content_list = message.get("content", [])
            for content in content_list:
                if "text" in content:
                    bot_reply += content["text"] + " "
        
        bot_reply = bot_reply.strip()
        
        # Count output tokens
        output_token_count = count_tokens(bot_reply)
        
        # Calculate cost
        input_token_cost = (input_token_count / 1000) * price_per_1000_input_tokens
        output_token_cost = (output_token_count / 1000) * price_per_1000_output_tokens
        total_cost = input_token_cost + output_token_cost
        
        logger.info(f"Input Tokens: {input_token_count}, Output Tokens: {output_token_count}, Total Cost: ${total_cost:.4f}")

        # Print results for terminal output
        print("\n===== Amazon Nova Pro Response =====")
        print(f"Reply: {bot_reply}")
        print(f"Input Tokens: {input_token_count}")
        print(f"Output Tokens: {output_token_count}")
        print(f"Total Cost: ${total_cost:.4f}\n")
        
    except Exception as e:
        logger.error("Error processing request: %s", str(e))
        print("\nError: Unable to process request.")

# Run the function in VS Code Terminal
if __name__ == "__main__":
    user_input = input("Enter your message for Nova Pro: ")
    invoke_nova_pro(user_input)
