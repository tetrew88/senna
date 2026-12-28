"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileLifeCycleEvents.secretKeyFileInitialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyFileInitialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyFileInitialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyFileInitialized
    target = SecretKeyFileTarget()
