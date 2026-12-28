"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyLifeCycleEvents.secretKeyUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyUpdated
    target = SecretKeyTarget()
