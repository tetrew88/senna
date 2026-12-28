"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyStateEvents.secretKeyModificationDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyModificationDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyModificationDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyModificationDenied
    target = SecretKeyTarget()
