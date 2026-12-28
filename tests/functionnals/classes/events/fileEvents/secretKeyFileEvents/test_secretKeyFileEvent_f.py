"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyFileEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyFileEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyFileEvent
    target = SecretKeyFileTarget()
