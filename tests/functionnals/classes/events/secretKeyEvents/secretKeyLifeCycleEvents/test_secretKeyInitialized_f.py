"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyLifeCycleEvents.secretKeyInitialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyInitialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyInitialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyInitialized
    target = SecretKeyTarget()
