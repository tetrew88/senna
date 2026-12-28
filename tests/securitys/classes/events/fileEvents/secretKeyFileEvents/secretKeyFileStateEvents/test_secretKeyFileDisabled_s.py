"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileStateEvents.secretKeyFileDisabled import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyFileDisabled_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyFileDisabled

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyFileDisabled
    target = SecretKeyFileTarget()
