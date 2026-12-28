"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileAccessEvents.secretKeyFileAccessEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyFileAccessEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyFileAccessEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyFileAccessEvent
    target = SecretKeyFileTarget()
