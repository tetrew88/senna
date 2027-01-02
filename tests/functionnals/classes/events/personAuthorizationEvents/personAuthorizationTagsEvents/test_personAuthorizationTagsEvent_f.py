"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationTagsEvents.personAuthorizationTagsEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAuthorizationTagsEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAuthorizationTagsEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAuthorizationTagsEvent
    target = PersonAuthorizationTarget()
