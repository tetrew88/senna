"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileLifeCycleEvents.secretKeyFileExpired import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyFileExpired_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyFileExpired

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyFileExpired
    target = SecretKeyFileTarget()
