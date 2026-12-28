"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileAccessEvents.secretKeyFileInspected import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyFileInspected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyFileInspected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyFileInspected
    target = SecretKeyFileTarget()
