"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileTagsEvents.secretKeyFileTagRemoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyFileTagRemoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyFileTagRemoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyFileTagRemoved
    target = SecretKeyFileTarget()
