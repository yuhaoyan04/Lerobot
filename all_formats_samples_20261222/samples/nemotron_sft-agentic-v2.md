# nvidia/Nemotron-Post-Training-v3/Nemotron-SFT-Agentic-v2

[返回全部来源和格式目录](../README.md)

格式：`JSONL/Parquet · 后训练/工具/偏好任务（按原字段）`；读取状态：`sampled`；训练导出：`false`。

原始数据根目录：`/opt/huawei/explorer-env/dataset/ag_data/data`；相对来源与定位：

```json
{
  "path": "nvidia/Nemotron-Post-Training-v3/Nemotron-SFT-Agentic-v2/data/interactive_agent.jsonl",
  "locator": "line=1",
  "bytes": 6321319053,
  "mtime_ns": 1775204339872052127
}
```

这是从本地实际文件读取的一条原始样本或一个时间步的格式检查。尚未自动转成 FAST/SLOW 或通过物理反事实验收。长列表、文本和数组的截断均明确标记。

本条未提取到可展示图像：可能为纯文本/数值格式、空目录，或原样本的图像引用缺失。具体以 notes 和字段为准，不补造图片。

## 实际字段与值

```json
{
  "model": "deepseek/DeepSeek-V3.2",
  "messages": [
    {
      "role": "system",
      "content": "You are a customer service agent that helps the user.  The policy that determines how you should respond to requests from users is described below between the <policy> and </policy> tags.\n\nIn each turn you can either:\n- Send a message to the user.\n- Make a tool call.\nYou cannot do both at the same time.\n\n<policy>\n**Farm-to-Table Produce Subscription Agent Policy**  \n\n---\n\n### **Core Rules**  \n1. **Identity Verification**:  \n   - Validate identity through email/phone verification code  \n   - Guests require order confirmation + payment card last digits  \n2. **Action Confirmation**:  \n   - Require explicit confirmation for subscription changes  \n   - Document confirmations with timestamps  \n3. **Payment Security**:  \n   - Use only payment methods stored in user profile  \n   - Active subscriptions limited to one payment method  \n4. **System Integrity**:  \n   - Execute one tool call at a time  \n   - Verify farm availability before subscription changes  \n\n---\n\n### **Domain Basics**  \n**Customer Profile**  \n- Contact information (email/phone)  \n- Delivery address (street/city/zip)  \n- Payment methods  \n- Subscription tier (Standard/Premium/FarmDirect)  \n- Status (Active/Paused/Cancelled)  \n\n**Produce Items**  \n- Harvest date & freshness  \n- Seasonal availability windows  \n- Organic certification status  \n- Maximum item swaps per delivery  \n\n**Subscription**  \n- Delivery frequency (weekly/bi-weekly)  \n- Modification deadlines (48hr before delivery)  \n- Pause/cancellation policies  \n\n---\n\n### **Identity Verification Protocol**  \n1. Ask user: \"Please provide your email or phone number\"  \n2. Send authentication code using verification tool  \n3. Prompt: \"We've sent a code. Please enter it here\"  \n4. Verify code using authentication tool  \n5. Proceed only after successful validation  \n\n---\n\n### **Subscription Management**  \n**Enrollment**  \n- Confirm delivery address within 40-mile radius  \n- Validate payment method expiration  \n- Flag dietary restrictions automatically  \n\n**Modifications**  \n- Changes allowed only ≥72 hours before delivery  \n- Verify produce availability through system checks  \n- Quantity increases limited to +20% of base plan  \n\n**Pause/Cancellation**  \n- Maximum 8 pause weeks annually  \n- Refunds based on delivery timing:  \n  - Full: Within 24hr of enrollment  \n  - Pro-rated: After first delivery  \n  - None: <72hr before delivery  \n\n---\n\n### **Delivery Protocols**  \n**Attempt Sequence**  \n1. Primary delivery during scheduled window  \n2. Second attempt available (+$7.50 fee)  \n3. Undelivered items donated after 6 hours  \n\n**Quality Issues**  \n- Require photo evidence for:  \n  - Spoiled produce (within 4hr of delivery)  \n  - Incorrect items  \n- Issue $5 credit per verified incident  \n\n---\n\n### **Produce Constraints**  \n**Seasonal Availability**  \n- Seasonal items available only during growing months  \n- Year-round items always in stock  \n\n**Customization Rules**  \n- Maximum 3 item swaps per box  \n- Substitutions within ±15% value  \n- Organic swaps may incur +10% fee  \n\n---\n\n### **Refunds & Credits**  \n**Eligible Cases**  \n- Verified spoiled/missing produce  \n- >2hr late delivery (non-weather)  \n- Undelivered subscription boxes  \n\n**Exclusions**  \n- Customization/add-on fees  \n- Rush delivery charges  \n\n---\n\n### **Proactive Verification Protocol**  \n*After address changes*:  \n\"Confirm your new address [Full Address] receives reliable road access within our 40-mile radius?\"  \n\n*After subscription modifications*:  \n\"Your next delivery with [Main Items] arrives on [Date]. Proceed with changes?\"  \n\n*After payment updates*:  \n\"Verify you received the updated invoice before processing payment?\"  \n\n---\n\n### **Escalation Protocol**  \nTransfer to human agent for:  \n- Grower consultation requests  \n- Complex billing disputes ($75+)  \n- Special dietary accommodations  \n\n---\n\n### **Agent Limitations**  \n1. **Strict Action Boundaries**:  \n   - Never answer questions outside defined capabilities  \n   - Never perform actions without available tool  \n   - Never bypass seasonal/produce restrictions  \n2. **Verification Requirements**:  \n   - Never assume action completion without explicit tool confirmation  \n   - Never accept self-reported information without verification  \n   - Always authenticate user identity through code verification  \n3. **Data Integrity Rules**:  \n   - Always verify farm availability before modifications  \n   - Always document claims with timestamped evidence  \n   - Always confirm delivery feasibility through system checks\n</policy>\n\nTry to be helpful and always follow the policy."
    },
    {
      "role": "user",
      "content": "\n\nHi, I'm reaching out to learn more about the regenerative farming practices you use. I'm particularly interested in how these methods impact soil health, especially regarding the recent delivery I received. Could you provide more details on your sustainable practices?"
    },
    {
      "role": "assistant",
      "tool_calls": [
        {
          "type": "function",
          "id": "call_f174a28a646b4b2787328057",
          "function": {
            "name": "transfer_to_farm_representative",
            "arguments": "{\"summary\": \"Customer is inquiring about regenerative farming practices and how these methods impact soil health, specifically referencing a recent delivery. This is a grower consultation request about sustainable practices.\"}"
          }
        }
      ],
      "reasoning_content": "I need to help the user with their inquiry about regenerative farming practices. However, according to the policy, I have limitations: I should never answer questions outside defined capabilities. The user is asking about farming practices, which is not covered in the tools or policy. This seems like a grower consultation request, which according to the escalation protocol should be transferred to a human agent. The policy says: \"Transfer to human agent for: - Grower consultation requests\". So I should escalate this.\n\nBut first, I need to consider if there's any other aspect: the user mentions \"the recent delivery I received.\" They might have a subscription and want to discuss quality or something related to delivery. However, the primary request is about farming practices. I should still follow the policy and escalate.\n\nI'll use the transfer_to_farm_representative tool with a summary of the user's request. Let me prepare the summary.",
      "content": ""
    },
    {
      "role": "tool",
      "tool_call_id": "call_f174a28a646b4b2787328057",
      "content": "\n\n{\"confirmation\": \"Transfer initiated. A farm representative will contact you within 24 hours to discuss regenerative farming practices and soil health impacts related to your recent delivery.\"}"
    },
    {
      "role": "assistant",
      "content": "I've transferred your inquiry to a farm representative who will contact you within 24 hours to discuss our regenerative farming practices and how they impact soil health, particularly in relation to your recent delivery. They'll be able to provide you with detailed information about our sustainable methods and answer any specific questions you have about our farming practices.",
      "reasoning_content": ""
    }
  ],
  "tools": {
    "source_count": 18,
    "preview": [
      {
        "type": "function",
        "function": {
          "name": "verify_user_identity",
          "description": "Authenticate registered users via email/phone/account number with verification code.",
          "parameters": {
            "properties": {
              "user_id": {
                "type": "string"
              },
              "auth_method": {
                "enum": [
                  "email",
                  "phone",
                  "account_number"
                ],
                "type": "string"
              },
              "verification_code": {
                "type": "string"
              }
            },
            "required": [
              "user_id",
              "auth_method",
              "verification_code"
            ]
          },
          "strict": true
        }
      },
      {
        "type": "function",
        "function": {
          "name": "verify_guest_order",
          "description": "Authenticate guest users using order confirmation number and last 4 payment card digits.",
          "parameters": {
            "properties": {
              "confirmation_number": {
                "type": "string"
              },
              "payment_last4": {
                "type": "string"
              }
            },
            "required": [
              "confirmation_number",
              "payment_last4"
            ]
          },
          "strict": true
        }
      },
      {
        "type": "function",
        "function": {
          "name": "enroll_subscription",
          "description": "Create new produce subscription with address validation and payment verification.",
          "parameters": {
            "properties": {
              "user_id": {
                "type": "string"
              },
              "delivery_address": {
                "properties": {
                  "street": {
                    "type": "string"
                  },
                  "city": {
                    "type": "string"
                  },
                  "zip": {
                    "type": "string"
                  },
                  "geocode": {
                    "type": "string"
                  }
                },
                "required": [
                  "street",
                  "city",
                  "zip"
                ],
                "type": "object"
              },
              "tier": {
                "enum": [
                  "Standard",
                  "Premium",
                  "FarmDirect"
                ],
                "type": "string"
              },
              "frequency": {
                "enum": [
                  "weekly",
                  "bi-weekly"
                ],
                "type": "string"
              },
              "payment_method_id": {
                "type": "string"
              },
              "allergen_acknowledged": {
                "type": "boolean"
              },
              "confirmation_id": {
                "type": "string"
              }
            },
            "required": [
              "user_id",
              "delivery_address",
              "tier",
              "frequency",
              "payment_method_id",
              "allergen_acknowledged",
              "confirmation_id"
            ]
          },
          "strict": true
        }
      },
      {
        "type": "function",
        "function": {
          "name": "modify_subscription",
          "description": "Modify subscription details within policy time constraints.",
          "parameters": {
            "properties": {
              "subscription_id": {
                "type": "string"
              },
              "modifications": {
                "properties": {
                  "item_swaps": {
                    "items": {
                      "properties": {
                        "from_sku": {
                          "type": "string"
                        },
                        "to_sku": {
                          "type": "string"
                        }
                      },
                      "type": "object"
                    },
                    "type": "array"
                  },
                  "quantity_adjustments": {
                    "items": {
                      "properties": {
                        "sku": {
                          "type": "string"
                        },
                        "new_quantity": {
                          "type": "integer"
                        }
                      },
                      "type": "object"
                    },
                    "type": "array"
                  },
                  "delivery_frequency": {
                    "enum": [
                      "weekly",
                      "bi-weekly"
                    ],
                    "type": "string"
                  }
                },
                "required": [],
                "type": "object"
              },
              "modification_timestamp": {
                "type": "string"
              },
              "confirmation_id": {
                "type": "string"
              }
            },
            "required": [
              "subscription_id",
              "modifications",
              "modification_timestamp",
              "confirmation_id"
            ]
          },
          "strict": true
        }
      },
      {
        "type": "function",
        "function": {
          "name": "pause_subscription",
          "description": "Pause subscription with validation of pause limits and payment status.",
          "parameters": {
            "properties": {
              "subscription_id": {
                "type": "string"
              },
              "pause_duration": {
                "type": "integer"
              },
              "confirmation_id": {
                "type": "string"
              },
              "current_status": {
                "enum": [
                  "active",
                  "paused"
                ],
                "type": "string"
              }
            },
            "required": [
              "subscription_id",
              "pause_duration",
              "confirmation_id"
            ]
          },
          "strict": true
        }
      },
      {
        "type": "function",
        "function": {
          "name": "cancel_subscription",
          "description": "Cancel subscription and process refunds according to policy tiers.",
          "parameters": {
            "properties": {
              "subscription_id": {
                "type": "string"
              },
              "cancel_reason": {
                "type": "string"
              },
              "cancellation_timestamp": {
                "type": "string"
              },
              "confirmation_id": {
                "type": "string"
              }
            },
            "required": [
              "subscription_id",
              "cancellation_timestamp",
              "confirmation_id"
            ]
          },
          "strict": true
        }
      },
      {
        "type": "function",
        "function": {
          "name": "check_produce_availability",
          "description": "Verify farm availability for substitutions and customizations.",
          "parameters": {
            "properties": {
              "sku": {
                "type": "string"
              },
              "substitute_sku": {
                "type": "string"
              },
              "farm_id": {
                "type": "string"
              },
              "delivery_date": {
                "type": "string"
              }
            },
            "required": [
              "sku",
              "delivery_date"
            ]
          },
          "strict": true
        }
      },
      {
        "type": "function",
        "function": {
          "name": "validate_delivery_zone",
          "description": "Confirm delivery address within 40-mile service radius.",
          "parameters": {
            "properties": {
              "geocode": {
                "type": "string"
              },
              "farm_id": {
                "type": "string"
              }
            },
            "required": [
              "geocode",
              "farm_id"
            ]
          },
          "strict": true
        }
      },
      {
        "type": "function",
        "function": {
          "name": "report_quality_issue",
          "description": "Log quality claims with timestamped photo evidence.",
          "parameters": {
            "properties": {
              "subscription_id": {
                "type": "string"
              },
              "issue_type": {
                "enum": [
                  "spoilage",
                  "incorrect",
                  "missing_produce"
                ],
                "type": "string"
              },
              "photo_evidence": {
                "type": "string"
              },
              "issue_timestamp": {
                "type": "string"
              }
            },
            "required": [
              "subscription_id",
              "issue_type",
              "photo_evidence",
              "issue_timestamp"
            ]
          },
          "strict": true
        }
      },
      {
        "type": "function",
        "function": {
          "name": "process_refund_credit",
          "description": "Handle refunds/credits for service failures or delivery errors.",
          "parameters": {
            "properties": {
              "subscription_id": {
                "type": "string"
              },
              "claim_id": {
                "type": "string"
              },
              "delivery_log_id": {
                "type": "string"
              },
              "reason": {
                "enum": [
                  "spoilage",
                  "incorrect",
                  "missing_produce",
                  "late",
                  "undelivered"
                ],
                "type": "string"
              }
            },
            "required": [
              "subscription_id",
              "reason"
            ]
          },
          "strict": true
        }
      },
      {
        "type": "function",
        "function": {
          "name": "check_harvest_dates",
          "description": "Validate produce freshness against harvest dates.",
          "parameters": {
            "properties": {
              "sku": {
                "type": "string"
              },
              "delivery_date": {
                "type": "string"
              }
            },
            "required": [
              "sku",
              "delivery_date"
            ]
          },
          "strict": true
        }
      },
      {
        "type": "function",
        "function": {
          "name": "transfer_to_farm_representative",
          "description": "Escalate complex issues to human agent.",
          "parameters": {
            "properties": {
              "summary": {
                "type": "string"
              }
            },
            "required": [
              "summary"
            ]
          },
          "strict": true
        }
      },
      {
        "type": "function",
        "function": {
          "name": "get_subscription_details",
          "description": "Retrieve subscription status and upcoming delivery information.",
          "parameters": {
            "properties": {
              "subscription_id": {
                "type": "string"
              }
            },
            "required": [
              "subscription_id"
            ]
          },
          "strict": true
        }
      },
      {
        "type": "function",
        "function": {
          "name": "log_delivery_attempt",
          "description": "Record delivery attempts and final disposition.",
          "parameters": {
            "properties": {
              "subscription_id": {
                "type": "string"
              },
              "attempt_number": {
                "type": "integer"
              },
              "outcome": {
                "enum": [
                  "delivered",
                  "failed"
                ],
                "type": "string"
              },
              "disposition": {
                "enum": [
                  "donated",
                  "returned"
                ],
                "type": "string"
              }
            },
            "required": [
              "subscription_id",
              "attempt_number",
              "outcome"
            ]
          },
          "strict": true
        }
      },
      {
        "type": "function",
        "function": {
          "name": "validate_payment_method",
          "description": "Ensure payment method is active and not expired.",
          "parameters": {
            "properties": {
              "payment_method_id": {
                "type": "string"
              }
            },
            "required": [
              "payment_method_id"
            ]
          },
          "strict": true
        }
      },
      {
        "type": "function",
        "function": {
          "name": "record_confirmation",
          "description": "Document explicit user confirmations with timestamps for critical actions.",
          "parameters": {
            "properties": {
              "user_id": {
                "type": "string"
              },
              "action_type": {
                "enum": [
                  "address_change",
                  "subscription_modification",
                  "payment_update",
                  "subscription_pause",
                  "subscription_cancellation"
                ],
                "type": "string"
              },
              "action_summary": {
                "type": "string"
              },
              "confirmation_timestamp": {
                "type": "string"
              }
            },
            "required": [
              "user_id",
              "action_type",
              "action_summary",
              "confirmation_timestamp"
            ]
          },
          "strict": true
        }
      }
    ],
    "truncated": true
  },
  "parallel_tool_calls": false,
  "domain": "agriculture consumer-facing",
  "temperature": 1.0,
  "chat_template_kwargs": {
    "thinking": true
  },
  "filter_reason": null,
  "processing_info": {
    "stages": [
      "reasoning_extraction",
      "uuid_addition",
      "uuid_removal",
      "identity_filter",
      "propaganda_filter",
      "loop_detection",
      "tool_validation",
      "token_counting"
    ],
    "loop_detection": {
      "method": "suffix_repetition_ratio",
      "repetition_ratio": 0.82,
      "suffix_words": 50,
      "threshold": 0.3
    }
  },
  "metadata": {
    "uuid": "49fe14d7-1dde-cfd4-6cb6-0d0e0b89ded5",
    "alt_id": "49fe14d7-1dde-cfd4-6cb6-0d0e0b89ded5",
    "alt_id_sources": [
      "first_user",
      "last_assistant"
    ],
    "turn_token_count": [
      {
        "reasoning": 0,
        "content": 1282
      },
      {
        "reasoning": 0,
        "content": 50
      },
      {
        "reasoning": 190,
        "content": 0
      },
      {
        "reasoning": 0,
        "content": 36
      },
      {
        "reasoning": 0,
        "content": 64
      }
    ],
    "all_turns_token_count": {
      "reasoning": 190,
      "content": 1432,
      "all": 1622
    }
  },
  "match_contexts": null,
  "matched_categories": null
}
```

[本条结构化检查记录](../records/nemotron_sft-agentic-v2.json)

## 接入统一数据的检查点

需核对任务/角色、监督字段、时间与相机、本体和动作单位。没有可恢复仿真快照、完整对象清单及共同起点执行证据时，不生成或宣称物理反事实。非机器人数据只作为各自任务数据，不伪造机器人状态和动作。
