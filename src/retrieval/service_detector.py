SERVICES = {

    "s3": [
        "s3",
        "bucket",
        "object storage",
        "versioning",
        "lifecycle",
        "storage class"
    ],

    "ec2": [
        "ec2",
        "instance",
        "ami",
        "security group",
        "autoscaling",
        "elastic ip",
        "ebs"
    ],

    "iam": [
        "iam",
        "role",
        "policy",
        "permission",
        "user",
        "group",
        "identity",
        "access key",
        "authorization"
    ],

    "lambda": [
        "lambda",
        "serverless",
        "function",
        "event source",
        "trigger",
        "runtime"
    ],

    "bedrock": [
        "bedrock",
        "foundation model",
        "claude",
        "titan",
        "llm",
        "generative ai",
        "agent",
        "knowledge base"
    ],

    "vpc": [
        "vpc",
        "subnet",
        "route table",
        "internet gateway",
        "nat gateway",
        "network acl",
        "vpc peering"
    ],

    "rds": [
        "rds",
        "database",
        "mysql",
        "postgresql",
        "sql server",
        "oracle",
        "backup",
        "snapshot",
        "multi-az"
    ],

    "aurora": [
        "aurora",
        "aurora mysql",
        "aurora postgresql",
        "cluster",
        "reader endpoint",
        "writer endpoint",
        "serverless"
    ],

    "dynamodb": [
        "dynamodb",
        "table",
        "partition key",
        "sort key",
        "nosql",
        "global secondary index",
        "gsi",
        "lsi"
    ],

    "wellarchitected": [
        "well architected",
        "well-architected",
        "framework",
        "operational excellence",
        "security",
        "reliability",
        "performance efficiency",
        "cost optimization",
        "sustainability"
    ]
}


def detect_service(question):

    question = question.lower()

    for service, keywords in SERVICES.items():

        for keyword in keywords:

            if keyword in question:
                return service

    return None