# LangGraph AI Chatbot - Car Rental Assistant

A conversational AI assistant for car rental services built with LangGraph workflow orchestration. This project demonstrates a practical implementation of LangGraph for creating intelligent chatbots with rule-based routing and memory management.

## Features

- **Workflow Orchestration**: LangGraph-powered conversation flow with conditional routing
- **FAQ System**: Rule-based question matching with exact answers and suggestions
- **Search Integration**: Fallback mechanism for queries not covered by FAQ
- **Human Escalation**: Intelligent routing to human agents for edge cases
- **Conversation Memory**: SQLite-based conversation history with context preservation
- **Modular Architecture**: Clean separation of concerns with tool-based design

## Technology Stack

- **Framework**: LangGraph for workflow orchestration
- **Database**: SQLite for conversation persistence
- **Architecture**: Rule-based routing with tool integration
- **Memory**: Stateful conversation management
- **Language**: Python 3.8+

## Quick Start

### Prerequisites
- Python 3.8+
- LangGraph library
- SQLite (included with Python)

### Installation

```bash
# Clone the repository
git clone https://github.com/shaiiikh/langgraph-ai-chatbot.git
cd langgraph-ai-chatbot

# Install dependencies
pip install -r requirements.txt

# Run the chatbot
python langgraph_workflow.py
```

### Usage

1. Enter a numeric user ID when prompted
2. Start chatting with the bot about car rentals
3. The system automatically routes queries through appropriate tools
4. Conversation context is maintained across sessions

## Architecture Overview

```
├── langgraph_workflow.py    # Main workflow orchestration
├── tools.py                 # Tool implementations (FAQ, Search, Human)
├── memory.py               # Conversation state management
├── config.py               # Configuration and database settings
├── faq_data.json          # Knowledge base with 30+ Q&A pairs
├── chatbot_memory.db      # Persistent conversation storage
└── requirements.txt        # Python dependencies
```

## Workflow Design

1. **Input Processing**: User query analysis and keyword detection
2. **Escalation Check**: Evaluate if human intervention is required
3. **FAQ Lookup**: Rule-based search through knowledge base
4. **Search Tool**: Fallback mechanism for complex queries
5. **Memory Update**: Store conversation context for continuity

## Testing Examples

| Query | Expected Behavior |
|-------|------------------|
| "What documents do I need?" | FAQ exact match response |
| "Car rental requirements" | FAQ suggestions with options |
| "Ali" | Search tool activation |
| "Who am I?" | Human escalation trigger |
| "Inappropriate content" | Escalation to human agent |

## Technical Implementation

- LangGraph workflow with StateGraph
- Three distinct tool types (FAQ, Search, Human)
- Conditional routing logic with fallback mechanisms
- State management with persistent memory
- API function endpoints for integration
- Comprehensive knowledge base

## Configuration

### Database Management
- **Storage**: SQLite database for conversation persistence
- **Reset**: Delete `chatbot_memory.db` to clear conversation history
- **Backup**: Database files can be backed up and restored

### Knowledge Base
- **Location**: `faq_data.json` contains Q&A database
- **Format**: JSON structure with questions and answers
- **Extensibility**: Easy to add new Q&A pairs

## Development

### Adding New Tools
1. Implement tool function in `tools.py`
2. Register tool in workflow
3. Update routing logic as needed

### Extending Knowledge Base
1. Add Q&A pairs to `faq_data.json`
2. Test with various query formats
3. Validate response accuracy

## Contributing

We welcome contributions from the AI engineering community:

1. Fork the repository
2. Create a feature branch
3. Implement your changes
4. Add tests for new functionality
5. Submit a pull request

## License

MIT License - see LICENSE file for details

## Related Projects

- [LangGraph Documentation](https://langchain-ai.github.io/langgraph/)
- [Conversational AI Best Practices](https://github.com/topics/conversational-ai)

---

For technical questions or contributions, please open an issue or submit a pull request.