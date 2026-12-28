"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileLifeCycleEvents.secretKeyFileInitialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyFileInitialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyFileInitialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyFileInitialized
    target = SecretKeyFileTarget()
