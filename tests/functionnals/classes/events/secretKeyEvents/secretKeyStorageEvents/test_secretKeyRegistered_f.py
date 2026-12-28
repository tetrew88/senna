"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyStorageEvents.secretKeyRegistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyRegistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyRegistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyRegistered
    target = SecretKeyTarget()
