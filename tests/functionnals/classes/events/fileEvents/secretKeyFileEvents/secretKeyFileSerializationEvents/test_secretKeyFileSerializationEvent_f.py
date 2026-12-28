"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileSerializationEvents.secretKeyFileSerializationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyFileSerializationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyFileSerializationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyFileSerializationEvent
    target = SecretKeyFileTarget()
