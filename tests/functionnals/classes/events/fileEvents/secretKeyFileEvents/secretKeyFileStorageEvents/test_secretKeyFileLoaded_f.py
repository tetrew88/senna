"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileStorageEvents.secretKeyFileLoaded import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyFileLoaded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyFileLoaded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyFileLoaded
    target = SecretKeyFileTarget()
