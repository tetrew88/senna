"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileLifeCycleEvents.secretKeyFileExpired import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyFileExpired_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyFileExpired

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyFileExpired
    target = SecretKeyFileTarget()
