"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationTagsEvents.personAuthorizationTagsUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAuthorizationTagsUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAuthorizationTagsUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAuthorizationTagsUpdated
    target = PersonAuthorizationTarget()
