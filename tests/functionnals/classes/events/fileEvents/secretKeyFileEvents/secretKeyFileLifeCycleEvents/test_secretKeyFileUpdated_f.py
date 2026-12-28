"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileLifeCycleEvents.secretKeyFileUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyFileUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyFileUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyFileUpdated
    target = SecretKeyFileTarget()
