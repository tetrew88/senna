"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationTagsEvents.personAuthorizationTagRemoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAuthorizationTagRemoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAuthorizationTagRemoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAuthorizationTagRemoved
    target = PersonAuthorizationTarget()
