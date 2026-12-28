"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileAccessEvents.secretKeyFileRead import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyFileRead_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyFileRead

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyFileRead
    target = SecretKeyFileTarget()
