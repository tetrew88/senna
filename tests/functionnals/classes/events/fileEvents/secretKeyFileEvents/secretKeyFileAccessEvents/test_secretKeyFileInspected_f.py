"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileAccessEvents.secretKeyFileInspected import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyFileInspected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyFileInspected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyFileInspected
    target = SecretKeyFileTarget()
