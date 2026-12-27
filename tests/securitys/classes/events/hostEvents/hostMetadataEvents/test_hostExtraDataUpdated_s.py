"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostMetadataEvents.hostExtraDataUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostExtraDataUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostExtraDataUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostExtraDataUpdated
    target = HostTarget()
