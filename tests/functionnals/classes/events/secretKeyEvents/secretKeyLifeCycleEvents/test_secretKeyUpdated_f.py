"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyLifeCycleEvents.secretKeyUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyUpdated
    target = SecretKeyTarget()
