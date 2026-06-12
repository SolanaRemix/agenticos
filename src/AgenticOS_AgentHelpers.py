import datetime
from typing import Any, Dict, List, Optional
from types import SimpleNamespace


class DynamicAgentHelper:
    def __init__(self, name: str, description: str, tags: List[str], capability: str):
        self.name = name
        self.description = description
        self.tags = tags
        self.capability = capability

    def execute(self, query: str, context: Dict[str, Any]) -> Dict[str, Any]:
        return {
            'helper': self.name,
            'description': self.description,
            'result': f"Executed helper '{self.name}' for query: {query}",
            'context': context,
        }


class AgenticOSMemoryStore:
    """Persistent-like memory store for AgenticOS dynamic agent reuse."""

    def __init__(self):
        self.memories: List[Dict[str, Any]] = []

    def store_experience(self, key: str, content: str, tags: Optional[List[str]] = None):
        self.memories.append({
            'key': key,
            'content': content,
            'tags': tags or [],
            'timestamp': datetime.datetime.utcnow().isoformat()
        })
        return self.memories[-1]

    def retrieve_relevant_memories(self, query: str, limit: int = 5):
        query_lower = query.lower()
        scored = []
        for memory in self.memories:
            score = sum(1 for token in query_lower.split() if token in memory['content'].lower())
            scored.append((score, memory))
        scored.sort(key=lambda item: item[0], reverse=True)
        return [memory for score, memory in scored[:limit] if score > 0]

    def summarize_memory(self, memory: Dict[str, Any]) -> str:
        content = memory.get('content', '')
        return content if len(content) < 140 else content[:137] + '...'

    def forget_memory(self, key: str) -> bool:
        original_count = len(self.memories)
        self.memories = [memory for memory in self.memories if memory['key'] != key]
        return len(self.memories) < original_count

    def list_memory_keys(self) -> List[str]:
        return [memory['key'] for memory in self.memories]

    def find_memory_by_tag(self, tag: str) -> List[Dict[str, Any]]:
        return [memory for memory in self.memories if tag in memory.get('tags', [])]

    def clear_memory(self) -> None:
        self.memories = []

    def update_memory(self, key: str, content: str, tags: Optional[List[str]] = None) -> Optional[Dict[str, Any]]:
        for memory in self.memories:
            if memory['key'] == key:
                memory['content'] = content
                memory['tags'] = tags or memory.get('tags', [])
                memory['timestamp'] = datetime.datetime.utcnow().isoformat()
                return memory
        return None

    def remember_user_preference(self, user_id: str, preference: str):
        return self.store_experience(
            f'user_pref:{user_id}',
            preference,
            tags=['preference', 'user']
        )

    def remember_agent_strategy(self, agent_type: str, strategy: str):
        return self.store_experience(
            f'agent_strategy:{agent_type}',
            strategy,
            tags=['strategy', 'agent']
        )

    def reuse_memory_for_query(self, query: str) -> List[str]:
        memories = self.retrieve_relevant_memories(query)
        return [self.summarize_memory(memory) for memory in memories]

    def memory_count(self) -> int:
        return len(self.memories)


class AgenticOSAgentHelperRegistry:
    """Registry of 22+ dynamic helpers for failover and reusable agent behavior."""

    def __init__(self):
        self.helpers: List[DynamicAgentHelper] = []
        self._initialize_helpers()

    def _initialize_helpers(self):
        helper_definitions = [
            ('context_summarizer', 'Condenses long conversation history into a compact summary.', ['summary', 'context'], 'summarization'),
            ('task_planner', 'Builds step-by-step execution plans from a request.', ['planning', 'workflow'], 'planning'),
            ('style_enforcer', 'Adjusts tone and format for enterprise communication.', ['style', 'tone'], 'formatting'),
            ('risk_assessor', 'Scans input for risk and compliance concerns.', ['risk', 'compliance'], 'assessment'),
            ('fact_checker', 'Evaluates factual claims and flags uncertain statements.', ['verification', 'facts'], 'verification'),
            ('code_validator', 'Validates code snippets and suggests fixes.', ['code', 'debug'], 'validation'),
            ('data_explorer', 'Interprets technical data and identifies meaningful patterns.', ['data', 'analysis'], 'analysis'),
            ('product_brief', 'Generates a concise product brief for stakeholders.', ['business', 'brief'], 'generation'),
            ('release_writer', 'Writes release notes with enterprise readiness in mind.', ['release', 'notes'], 'documentation'),
            ('security_checker', 'Evaluates requests for security and privacy exposure.', ['security', 'privacy'], 'assessment'),
            ('compliance_advisor', 'Maps output against corporate policy and regulations.', ['compliance', 'policy'], 'advisory'),
            ('debug_assistant', 'Offers debugging guidance for technical issues.', ['debug', 'fix'], 'assistance'),
            ('optimization_coach', 'Recommends efficiency and performance improvements.', ['optimization', 'performance'], 'recommendation'),
            ('integration_architect', 'Designs integration patterns for API and services.', ['integration', 'architecture'], 'design'),
            ('message_rewriter', 'Reformats content for clearer enterprise communication.', ['rewrite', 'clarity'], 'writing'),
            ('requirements_refiner', 'Refines vague requirements into actionable items.', ['requirements', 'refinement'], 'refinement'),
            ('stakeholder_translator', 'Translates technical details for non-technical stakeholders.', ['stakeholder', 'communication'], 'translation'),
            ('technical_writer', 'Creates polished technical documentation and guides.', ['doc', 'technical'], 'documentation'),
            ('decision_support', 'Provides decision guidance and tradeoff analysis.', ['decision', 'tradeoff'], 'analysis'),
            ('workflow_automator', 'Identifies automation candidates inside processes.', ['workflow', 'automation'], 'automation'),
            ('audit_trail_logger', 'Tracks key decisions and stores audit-safe summaries.', ['audit', 'log'], 'tracking'),
            ('memory_recall_agent', 'Recalls previously stored memory relevant to the query.', ['memory', 'recall'], 'memory'),
            ('fallback_executor', 'Chooses a fallback helper when the primary path fails.', ['fallback', 'recovery'], 'failover'),
            ('emotion_calibrator', 'Adjusts messaging to match user sentiment and style.', ['emotion', 'tone'], 'calibration'),
        ]
        for name, description, tags, capability in helper_definitions:
            self.helpers.append(DynamicAgentHelper(name, description, tags, capability))

    def find_helpers(self, query: str) -> List[DynamicAgentHelper]:
        query_lower = query.lower()
        matches = []
        for helper in self.helpers:
            score = sum(1 for tag in helper.tags if tag in query_lower)
            if score > 0 or helper.name in query_lower:
                matches.append((score, helper))
        matches.sort(key=lambda item: item[0], reverse=True)
        return [helper for _, helper in matches]

    def select_fallback_helper(self, query: str) -> DynamicAgentHelper:
        matched = self.find_helpers(query)
        return matched[0] if matched else self.helpers[-1]

    def execute_helper_for_query(self, query: str, context: Dict[str, Any]) -> Dict[str, Any]:
        helper = self.select_fallback_helper(query)
        return helper.execute(query, context)

    def list_helpers(self) -> List[str]:
        return [helper.name for helper in self.helpers]

    def helper_count(self) -> int:
        return len(self.helpers)

    def register_helper(self, helper: DynamicAgentHelper):
        self.helpers.append(helper)
        return helper

    def remove_helper(self, name: str) -> bool:
        original_count = len(self.helpers)
        self.helpers = [helper for helper in self.helpers if helper.name != name]
        return len(self.helpers) < original_count

    def helper_info(self, name: str) -> Optional[Dict[str, str]]:
        for helper in self.helpers:
            if helper.name == name:
                return {
                    'name': helper.name,
                    'description': helper.description,
                    'capability': helper.capability,
                    'tags': ','.join(helper.tags)
                }
        return None
