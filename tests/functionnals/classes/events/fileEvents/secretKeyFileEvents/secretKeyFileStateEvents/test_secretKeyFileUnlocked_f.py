"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileStateEvents.secretKeyFileUnlocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyFileUnlocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyFileUnlocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyFileUnlocked
    target = SecretKeyFileTarget()
