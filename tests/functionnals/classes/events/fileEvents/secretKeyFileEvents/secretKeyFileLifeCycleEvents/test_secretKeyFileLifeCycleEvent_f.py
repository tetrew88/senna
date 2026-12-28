"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileLifeCycleEvents.secretKeyFileLifeCycleEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyFileLifeCycleEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyFileLifeCycleEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyFileLifeCycleEvent
    target = SecretKeyFileTarget()
