#!/usr/bin/env python
# -*- coding: utf-8 -*-

from abc import ABC, abstractmethod
from typing import List, Optional

class Search(ABC):
    @abstractmethod
    def __init__(self):
        self.name = ""
        self.description = ""
        self.search_sites = {
            "stackoverflow": "site:stackoverflow.com",
            "github": "site:github.com",
            "medium": "site:medium.com",
            "dev": "site:dev.to",
            "hashnode": "site:hashnode.com",
            
            "arxiv": "site:arxiv.org",
            "sciencedirect": "site:sciencedirect.com",
            "springer": "site:springer.com",
            "ieee": "site:ieee.org",
            "acm": "site:dl.acm.org",
            "nature": "site:nature.com",
            "science": "site:science.org",
            
            "python": "site:python.org",
            "mozilla": "site:developer.mozilla.org",
            "microsoft": "site:learn.microsoft.com",
            "aws": "site:docs.aws.amazon.com",
            "google": "site:developers.google.com",
            
            "wikipedia": "site:wikipedia.org",
            "geeksforgeeks": "site:geeksforgeeks.org",
            "w3schools": "site:w3schools.com",
            "tutorialspoint": "site:tutorialspoint.com",
            
            "huggingface": "site:huggingface.co",
            "pytorch": "site:pytorch.org",
            "tensorflow": "site:tensorflow.org",
            "paperswithcode": "site:paperswithcode.com",
            "distill": "site:distill.pub",
            
            "quora": "site:quora.com",
            "zhihu": "site:zhihu.com",
            "reddit": "site:reddit.com"
        }

    @abstractmethod
    def search(self, query: str) -> Optional[str]:
        pass

    @abstractmethod
    async def search_async(self, query: str, site: str = None) -> str:
        pass

    @abstractmethod
    async def search_batch(self, queries: list[str], site: str = None) -> list[str]:
        pass