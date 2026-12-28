"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyStorageEvents.secretKeyLoaded import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyLoaded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyLoaded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyLoaded
    target = SecretKeyTarget()
