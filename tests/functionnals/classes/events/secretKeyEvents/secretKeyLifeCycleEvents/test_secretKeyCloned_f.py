"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyLifeCycleEvents.secretKeyCloned import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyCloned_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyCloned

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyCloned
    target = SecretKeyTarget()
