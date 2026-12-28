"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyLifeCycleEvents.secretKeyLifeCycleEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyLifeCycleEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyLifeCycleEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyLifeCycleEvent
    target = SecretKeyTarget()
