"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileLifeCycleEvents.secretKeyFileCloned import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyFileCloned_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyFileCloned

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyFileCloned
    target = SecretKeyFileTarget()
