class AgenticOSArchitectures:
    """Complete Claude-inspired architecture specifications."""

    AGENTICOS_THINK_ARCHITECTURE = {
        "parameters": 1780000000000,
        "num_layers": 128,
        "num_attention_heads": 128,
        "num_kv_heads": 8,
        "head_dim": 128,
        "hidden_size": 16384,
        "intermediate_size": 65536,
        "max_position_embeddings": 200000,
        "vocab_size": 100000,
        "rope_theta": 1000000.0,
        "attention_type": "MultiQueryAttention",
        "precision": {
            "training": "bfloat16",
            "inference": "bfloat16",
            "quantization": "int8_optional"
        },
        "parallelism": {
            "tensor_parallel": 8,
            "pipeline_parallel": 16,
            "data_parallel": 128
        }
    }

    AGENTICOS_FLASH_ARCHITECTURE = {
        "parameters": 435000000000,
        "num_layers": 96,
        "num_attention_heads": 96,
        "num_kv_heads": 8,
        "head_dim": 128,
        "hidden_size": 12288,
        "intermediate_size": 49152,
        "max_position_embeddings": 150000,
        "vocab_size": 80000,
        "rope_theta": 500000.0,
        "attention_type": "GroupedQueryAttention",
        "precision": {
            "training": "bfloat16",
            "inference": "bfloat16"
        },
        "parallelism": {
            "tensor_parallel": 4,
            "pipeline_parallel": 8,
            "data_parallel": 256
        }
    }

    AGENTICOS_BASIC_ARCHITECTURE = {
        "parameters": 23000000000,
        "num_layers": 40,
        "num_attention_heads": 40,
        "num_kv_heads": 40,
        "head_dim": 128,
        "hidden_size": 5120,
        "intermediate_size": 20480,
        "max_position_embeddings": 100000,
        "vocab_size": 50000,
        "rope_theta": 100000.0,
        "attention_type": "MultiHeadAttention",
        "precision": {
            "training": "bfloat16",
            "inference": "bfloat16"
        },
        "parallelism": {
            "tensor_parallel": 2,
            "pipeline_parallel": 4,
            "data_parallel": 512
        }
    }

    @classmethod
    def get_spec(cls, model_name):
        return getattr(cls, model_name.upper() + "_ARCHITECTURE", None)
