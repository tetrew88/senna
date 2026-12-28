"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileStateEvents.secretKeyFileConformityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyFileConformityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyFileConformityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyFileConformityChecked
    target = SecretKeyFileTarget()
