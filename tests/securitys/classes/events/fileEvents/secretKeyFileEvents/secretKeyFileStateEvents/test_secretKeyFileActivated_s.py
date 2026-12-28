"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileStateEvents.secretKeyFileActivated import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyFileActivated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyFileActivated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyFileActivated
    target = SecretKeyFileTarget()
