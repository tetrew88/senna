"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileTagsEvents.secretKeyFileTagAdded import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyFileTagAdded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyFileTagAdded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyFileTagAdded
    target = SecretKeyFileTarget()
