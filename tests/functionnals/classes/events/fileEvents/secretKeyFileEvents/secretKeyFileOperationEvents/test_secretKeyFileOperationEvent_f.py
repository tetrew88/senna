"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileOperationEvents.secretKeyFileOperationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyFileOperationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyFileOperationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyFileOperationEvent
    target = SecretKeyFileTarget()
