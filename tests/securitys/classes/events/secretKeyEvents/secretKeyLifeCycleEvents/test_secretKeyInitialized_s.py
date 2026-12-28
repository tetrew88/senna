"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyLifeCycleEvents.secretKeyInitialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyInitialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyInitialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyInitialized
    target = SecretKeyTarget()
