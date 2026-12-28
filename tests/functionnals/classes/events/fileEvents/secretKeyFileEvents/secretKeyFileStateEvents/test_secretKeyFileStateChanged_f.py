"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileStateEvents.secretKeyFileStateChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyFileStateChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyFileStateChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyFileStateChanged
    target = SecretKeyFileTarget()
