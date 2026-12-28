"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyOperationEvents.secretKeyOperationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyOperationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyOperationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyOperationEvent
    target = SecretKeyTarget()
