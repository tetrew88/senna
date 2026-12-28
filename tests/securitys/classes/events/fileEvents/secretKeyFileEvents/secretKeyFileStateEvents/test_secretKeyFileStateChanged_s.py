"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileStateEvents.secretKeyFileStateChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyFileStateChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyFileStateChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyFileStateChanged
    target = SecretKeyFileTarget()
