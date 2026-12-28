"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyOperationEvents.secretKeyReplaced import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyReplaced_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyReplaced

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyReplaced
    target = SecretKeyTarget()
