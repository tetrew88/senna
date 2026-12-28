"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileLifeCycleEvents.secretKeyFileCreated import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyFileCreated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyFileCreated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyFileCreated
    target = SecretKeyFileTarget()
