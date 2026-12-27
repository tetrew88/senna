"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processMetadataEvents.processIdentityUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_processIdentityUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessIdentityUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessIdentityUpdated
    target = ProcessTarget()
