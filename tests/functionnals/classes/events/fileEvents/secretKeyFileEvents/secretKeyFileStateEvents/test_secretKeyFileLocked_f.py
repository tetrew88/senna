"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileStateEvents.secretKeyFileLocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyFileLocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyFileLocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyFileLocked
    target = SecretKeyFileTarget()
