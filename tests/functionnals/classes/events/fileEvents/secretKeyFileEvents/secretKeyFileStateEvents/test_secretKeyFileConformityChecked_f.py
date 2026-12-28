"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileStateEvents.secretKeyFileConformityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyFileConformityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyFileConformityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyFileConformityChecked
    target = SecretKeyFileTarget()
