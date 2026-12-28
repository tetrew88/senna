"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyLifeCycleEvents.secretKeyCreated import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyCreated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyCreated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyCreated
    target = SecretKeyTarget()
