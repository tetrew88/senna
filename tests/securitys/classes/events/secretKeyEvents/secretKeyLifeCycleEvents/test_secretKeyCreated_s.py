"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyLifeCycleEvents.secretKeyCreated import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyCreated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyCreated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyCreated
    target = SecretKeyTarget()
