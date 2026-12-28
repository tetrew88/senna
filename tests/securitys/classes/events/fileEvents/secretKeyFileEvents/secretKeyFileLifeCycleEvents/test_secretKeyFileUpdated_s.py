"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileLifeCycleEvents.secretKeyFileUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyFileUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyFileUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyFileUpdated
    target = SecretKeyFileTarget()
