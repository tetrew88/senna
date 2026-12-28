"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileStorageEvents.secretKeyFileRegistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyFileRegistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyFileRegistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyFileRegistered
    target = SecretKeyFileTarget()
