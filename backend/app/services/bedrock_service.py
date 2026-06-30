import boto3

bedrock = boto3.client(
    "bedrock-runtime",
    region_name="ap-south-1"
)

MODEL_ID = "arn:aws:bedrock:ap-south-1:881490100241:inference-profile/global.amazon.nova-2-lite-v1:0"


def ask_bedrock(question):
    response = bedrock.converse(
        modelId=MODEL_ID,
        messages=[
            {
                "role": "user",
                "content": [
                    {
                        "text": question
                    }
                ]
            }
        ],
        inferenceConfig={
            "maxTokens": 500,
            "temperature": 0.7
        }
    )

    return response["output"]["message"]["content"][0]["text"]