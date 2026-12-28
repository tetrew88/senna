"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileOperationEvents.secretKeyFileWriteEvents.secretKeyFileWriteEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyFileWriteEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyFileWriteEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyFileWriteEvent
    target = SecretKeyFileTarget()
