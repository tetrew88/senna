"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileLifeCycleEvents.secretKeyFileCreated import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyFileCreated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyFileCreated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyFileCreated
    target = SecretKeyFileTarget()
