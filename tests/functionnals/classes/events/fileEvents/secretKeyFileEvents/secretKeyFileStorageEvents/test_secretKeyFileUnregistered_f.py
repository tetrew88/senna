"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileStorageEvents.secretKeyFileUnregistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyFileUnregistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyFileUnregistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyFileUnregistered
    target = SecretKeyFileTarget()
