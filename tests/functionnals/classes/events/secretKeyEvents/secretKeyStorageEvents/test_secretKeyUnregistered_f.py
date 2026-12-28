"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyStorageEvents.secretKeyUnregistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyUnregistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyUnregistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyUnregistered
    target = SecretKeyTarget()
