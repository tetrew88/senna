"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationTagsEvents.personAuthorizationTagRemoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAuthorizationTagRemoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAuthorizationTagRemoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAuthorizationTagRemoved
    target = PersonAuthorizationTarget()
