"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyLifeCycleEvents.secretKeyTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyTimeToLiveResetted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyTimeToLiveResetted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyTimeToLiveResetted
    target = SecretKeyTarget()
