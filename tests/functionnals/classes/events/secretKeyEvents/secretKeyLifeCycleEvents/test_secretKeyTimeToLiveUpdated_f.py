"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyLifeCycleEvents.secretKeyTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyTimeToLiveUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyTimeToLiveUpdated
    target = SecretKeyTarget()
