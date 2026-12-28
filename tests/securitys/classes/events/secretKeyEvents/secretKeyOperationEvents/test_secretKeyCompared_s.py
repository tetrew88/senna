"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyOperationEvents.secretKeyCompared import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyCompared_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyCompared

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyCompared
    target = SecretKeyTarget()
