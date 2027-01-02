"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationTagsEvents.personAuthorizationTagsEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAuthorizationTagsEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAuthorizationTagsEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAuthorizationTagsEvent
    target = PersonAuthorizationTarget()
