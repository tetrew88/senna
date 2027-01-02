"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationMetadataEvents.personAuthorizationMetadataEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAuthorizationMetadataEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAuthorizationMetadataEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAuthorizationMetadataEvent
    target = PersonAuthorizationTarget()
