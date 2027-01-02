"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationTagsEvents.personAuthorizationTagAdded import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAuthorizationTagAdded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAuthorizationTagAdded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAuthorizationTagAdded
    target = PersonAuthorizationTarget()
