## GLM-5 model

curl -X POST "https://api.us-west-2.modal.direct/v1/chat/completions" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $MODAL_API_KEY" \
  -d '{"model": "zai-org/GLM-5-FP8", "messages": [{"role": "user", "content": "How many r-s are in strawberry?"}], "max_tokens": 500}'


export MODAL_API_KEY=na
export MODAL_BASE_URL=https://api.us-west-2.modal.direct/v1/chat/completions
#export MODAL_OPENAI_API_VERSION=2025-03-01-preview
inspect eval main.py --model openai-api/modal/zai-org/GLM-5-FP8

inspect eval main.py --model openrouter/openai/gpt-oss-20b:free
