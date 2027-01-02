"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationTagsEvents.personAuthorizationTagAdded import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAuthorizationTagAdded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAuthorizationTagAdded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAuthorizationTagAdded
    target = PersonAuthorizationTarget()
