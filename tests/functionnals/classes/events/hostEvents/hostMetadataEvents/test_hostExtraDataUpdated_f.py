"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostMetadataEvents.hostExtraDataUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostExtraDataUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostExtraDataUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostExtraDataUpdated
    target = HostTarget()
