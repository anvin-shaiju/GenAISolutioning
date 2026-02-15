import json
import boto3
import logging

# Configure logging
logger = logging.getLogger()
logger.setLevel(logging.INFO)

# Initialize Bedrock client
bedrock_client = boto3.client('bedrock-runtime', region_name='us-east-1')

# Updated Pricing for Amazon Nova Pro
price_per_1000_input_tokens = 0.0008
price_per_1000_output_tokens = 0.0032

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
        
        # Invoke the Nova model
        response = bedrock_client.invoke_model(
            modelId='amazon.nova-pro-v1:0',
            body=json.dumps(payload),
            accept='application/json',
            contentType='application/json'
        )
        
        # Ensure response body is properly parsed
        response_text = response["body"].read().decode("utf-8")
        try:
            response_body = json.loads(response_text)
        except json.JSONDecodeError:
            logger.error("Failed to decode JSON response: %s", response_text)
            print("\nError: Invalid JSON response from Bedrock.")
            return
        
        # Extract bot reply
        bot_reply = ""
        if "output" in response_body:
            message = response_body["output"].get("message", {})
            content_list = message.get("content", [])
            for content in content_list:
                if "text" in content:
                    bot_reply += content["text"] + " "
            bot_reply = bot_reply.strip()
        
        # Extract token counts from response metadata
        usage = response_body.get("usage", {})
        input_token_count = usage.get("inputTokens", 0)
        output_token_count = usage.get("outputTokens", 0)
        
        # Calculate cost separately for input and output
        input_token_cost = (input_token_count / 1000) * price_per_1000_input_tokens
        output_token_cost = (output_token_count / 1000) * price_per_1000_output_tokens
        total_cost = input_token_cost + output_token_cost
        
        logger.info(f"Input Tokens: {input_token_count}, Input Cost: ${input_token_cost:.4f}")
        logger.info(f"Output Tokens: {output_token_count}, Output Cost: ${output_token_cost:.4f}")
        logger.info(f"Total Cost: ${total_cost:.4f}")
        
        # Print results for terminal execution
        print("\n===== Amazon Nova Pro Response =====")
        print(f"Reply: {bot_reply}")
        print(f"Input Tokens: {input_token_count}")
        print(f"Output Tokens: {output_token_count}")
        print(f"Input Cost: ${input_token_cost:.4f}")
        print(f"Output Cost: ${output_token_cost:.4f}")
        print(f"Total Cost: ${total_cost:.4f}\n")
        
    except Exception as e:
        logger.error("Error processing request: %s", str(e))
        print("\nError: Unable to process request.")

# Run the function in VS Code Terminal
if __name__ == "__main__":
    user_input = input("Enter your message for Nova Pro: ")
    invoke_nova_pro(user_input)
