"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyOperationEvents.secretKeyReplaced import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyReplaced_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyReplaced

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyReplaced
    target = SecretKeyTarget()
