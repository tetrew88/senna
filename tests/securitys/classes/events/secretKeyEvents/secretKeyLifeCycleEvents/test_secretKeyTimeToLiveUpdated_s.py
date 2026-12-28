"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyLifeCycleEvents.secretKeyTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyTimeToLiveUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyTimeToLiveUpdated
    target = SecretKeyTarget()
